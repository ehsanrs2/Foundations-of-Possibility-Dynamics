"""S6c.1: finite G2 vs external TINA reachability. Development only."""
from __future__ import annotations
import argparse
from collections import defaultdict, deque
from dataclasses import dataclass, asdict
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import time


@dataclass(frozen=True)
class ActionSpec:
    name: str
    requires: tuple[str, ...]
    produces: str
    consumes: tuple[int, ...]
    yields: tuple[int, ...]
    generative: bool = False


@dataclass(frozen=True)
class CaseSpec:
    name: str
    initial: tuple[str, ...]
    goals: tuple[str, ...]
    stock: tuple[int, ...]
    horizon: int
    actions: tuple[ActionSpec, ...]
    ordinary: dict[str, int]
    constructive: dict[str, int]


def fixtures():
    A = ActionSpec
    build = A('build', ('seed',), 'bridge', (1,), (0,), True)
    serve = A('serve', ('bridge',), 'service', (0,), (0,))
    return (
        CaseSpec('construction', ('seed',), ('service', 'bridge'), (1,), 2,
                 (build, serve), {}, {'bridge': 1, 'service': 2}),
        CaseSpec('deadline', ('seed',), ('service', 'bridge'), (1,), 1,
                 (build, serve), {}, {'bridge': 1}),
        CaseSpec('stock_zero', ('seed',), ('service',), (0,), 3,
                 (build, serve), {}, {}),
        CaseSpec('already_held', ('seed', 'service'), ('service', 'never'), (0,), 0,
                 (), {'service': 0}, {'service': 0}),
        CaseSpec('backup_only', ('seed', 'wire'), ('service',), (1,), 2,
                 (build, serve, A('direct', ('wire',), 'service', (0,), (0,))),
                 {'service': 1}, {'service': 1}),
        CaseSpec('individual_not_joint', ('seed',), ('a', 'b'), (1,), 2,
                 (A('a', ('seed',), 'a', (1,), (0,), True),
                  A('b', ('seed',), 'b', (1,), (0,), True)), {}, {'a': 1, 'b': 1}),
        CaseSpec('held_output_yield', ('seed',), ('service',), (0,), 3,
                 (A('collect', ('seed',), 'seed', (0,), (1,)),
                  A('use', ('seed',), 'service', (2,), (0,))),
                 {'service': 3}, {'service': 3}),
        CaseSpec('absent_then_held_yield', ('seed',), ('service', 'buffer'), (0,), 3,
                 (A('collect', ('seed',), 'buffer', (0,), (1,), True),
                  A('use', ('buffer',), 'service', (2,), (0,))),
                 {}, {'buffer': 1, 'service': 3}),
        CaseSpec('two_resources_and_and', ('seed',), ('service',), (1, 1), 3,
                 (A('a', ('seed',), 'a', (1, 0), (0, 0)),
                  A('b', ('seed',), 'b', (0, 1), (0, 0), True),
                  A('serve', ('a', 'b'), 'service', (0, 0), (0, 0))),
                 {}, {'service': 3}),
        CaseSpec('weighted_consumption', ('seed',), ('service',), (1,), 2,
                 (A('use', ('seed',), 'service', (2,), (0,)),), {}, {}),
        CaseSpec('output_required_but_absent', ('seed',), ('service',), (1,), 2,
                 (A('self', ('service',), 'service', (0,), (1,)),), {}, {}),
    )


def validate(c):
    if not (0 <= c.horizon <= 4 and 1 <= len(c.stock) <= 2 and
            1 <= len(c.goals) <= 4 and len(c.actions) <= 8):
        raise ValueError('outside frozen bounded profile')
    if len(set(c.goals)) != len(c.goals) or len({a.name for a in c.actions}) != len(c.actions):
        raise ValueError('duplicate identifiers')
    if any(type(x) is not int or not 0 <= x <= 4 for x in c.stock):
        raise ValueError('invalid stock')
    for a in c.actions:
        if len(a.consumes) != len(c.stock) or len(a.yields) != len(c.stock):
            raise ValueError('resource dimension mismatch')
        if any(type(x) is not int or not 0 <= x <= 4 for x in a.consumes + a.yields):
            raise ValueError('invalid arc weight')


def export_net(c, construction):
    """Generate P/T net from action declarations, never G2 states or answers."""
    validate(c)
    caps = sorted(set(c.initial) | set(c.goals) | {a.produces for a in c.actions} |
                  {x for a in c.actions for x in a.requires})
    idx = {g: i for i, g in enumerate(caps)}
    pos = lambda g: f'p{idx[g]}'
    neg = lambda g: f'n{idx[g]}'
    lines = ['net bounded_profile']
    for g in caps:
        lines += [f'pl {pos(g)} ({int(g in c.initial)})',
                  f'pl {neg(g)} ({int(g not in c.initial)})']
    lines += [f'pl r{i} ({x})' for i, x in enumerate(c.stock)]
    lines += [f'pl t{t} ({int(t == 0)})' for t in range(c.horizon + 1)]
    labels = {}
    def transition(name, inp, out, kind, tick, goal=None):
        if name in labels:
            raise AssertionError('duplicate transition')
        labels[name] = (kind, tick, goal)
        def arcs(d):
            return ' '.join(p + (f'*{w}' if w != 1 else '')
                            for p, w in sorted(d.items()) if w)
        lines.append(f'tr {name} {arcs(inp)} -> {arcs(out)}')
    for t in range(c.horizon + 1):
        for i, g in enumerate(c.goals):
            arc = {f't{t}': 1, pos(g): 1}
            transition(f'probe_{t}_{i}', arc, arc, 'probe', t, g)
        if t == c.horizon:
            continue
        transition(f'wait_{t}', {f't{t}': 1}, {f't{t+1}': 1}, 'wait', t)
        for i, a in enumerate(c.actions):
            if a.generative and not construction:
                continue
            for held in (False, True):
                if not held and a.produces in a.requires:
                    continue
                inp, out = {f't{t}': 1}, {f't{t+1}': 1}
                for g in set(a.requires) - {a.produces}:
                    inp[pos(g)] = out[pos(g)] = 1
                inp[pos(a.produces) if held else neg(a.produces)] = 1
                out[pos(a.produces)] = 1
                inp.update({f'r{j}': w for j, w in enumerate(a.consumes) if w})
                out.update({f'r{j}': w for j, w in enumerate(a.yields) if w})
                transition(f'act_{t}_{i}_{int(held)}', inp, out, 'action', t)
    return '\n'.join(lines) + '\n', labels


HEADER = re.compile(r'des\s*\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*\)')
EDGE = re.compile(r'\(\s*(\d+)\s*,\s*"([A-Za-z0-9_]+)"\s*,\s*(\d+)\s*\)')


def read_aut(text, labels, horizon):
    """Strict AUT parser for generated safe identifiers; no guessed labels."""
    lines = [x.strip() for x in text.splitlines() if x.strip()]
    header = HEADER.fullmatch(lines[0]) if lines else None
    if not header:
        raise ValueError('invalid AUT header')
    initial, count, states = map(int, header.groups())
    if not 0 <= initial < states or count != len(lines) - 1:
        raise ValueError('truncated or invalid AUT')
    adjacency = defaultdict(list)
    seen = set()
    for line in lines[1:]:
        m = EDGE.fullmatch(line)
        if not m:
            raise ValueError(f'unexpected AUT edge: {line!r}')
        a, name, b = int(m[1]), m[2], int(m[3])
        if name not in labels or not (0 <= a < states and 0 <= b < states):
            raise ValueError('unrecognized label or state')
        if (a, name, b) in seen:
            raise ValueError('duplicate edge')
        seen.add((a, name, b))
        adjacency[a].append((name, b))
    ticks = {initial: 0}
    queue = deque([initial])
    observed = defaultdict(set)
    while queue:
        a = queue.popleft()
        tick = ticks[a]
        waits = 0
        for name, b in adjacency[a]:
            kind, t, goal = labels[name]
            if t != tick:
                raise ValueError('inconsistent clock label')
            if kind == 'probe':
                if a != b:
                    raise ValueError('probe changes marking')
                observed[goal].add(tick)
                next_tick = tick
            else:
                if tick >= horizon:
                    raise ValueError('transition beyond horizon')
                next_tick = tick + 1
                waits += kind == 'wait'
            if b in ticks and ticks[b] != next_tick:
                raise ValueError('inconsistent target clock')
            if b not in ticks:
                ticks[b] = next_tick
                queue.append(b)
        if tick < horizon and waits != 1:
            raise ValueError('missing or duplicate WAIT edge')
    if len(ticks) != states:
        raise ValueError('unreachable or missing declared states')
    return {g: sorted(ts) for g, ts in sorted(observed.items())}, states, count


def project_reference(c, construction):
    from experiments.p1_gate2 import Action, Fault, Model, bfs_postfault
    model = Model(initial=frozenset(c.initial), goals=frozenset(c.goals),
                  resources=tuple(f'r{i}' for i in range(len(c.stock))), stock=c.stock,
                  actions=tuple(Action(a.name, frozenset(a.requires), a.produces,
                                       a.consumes, a.yields, a.generative) for a in c.actions),
                  horizon=c.horizon, fault=Fault(0, frozenset(), (0,) * len(c.stock)))
    return dict(bfs_postfault(model, construction=construction))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(binary, directory):
    directory.mkdir(parents=True, exist_ok=False)
    report = {'classification': 'DEVELOPER_EXTERNAL_SOLVER_CONFORMANCE_ONLY',
              'external_solver_executed': False,
              'H1_confirmatory_samples': 0, 'field_labels': 0, 'sealed_families_accessed': False,
              'cases': [], 'status': 'INCOMPLETE'}
    def save():
        (directory / 'report.json').write_text(json.dumps(report, indent=2) + '\n')
    save()
    try:
        solver = shutil.which(binary)
        if solver is None:
            raise FileNotFoundError(f'TINA executable not found: {binary}')
        solver = str(Path(solver).resolve())
        report['binary_sha256'] = sha(Path(solver))
        report['binary_path'] = solver
        save()
        for c in fixtures():
            result = {'case': asdict(c), 'arms': {}}
            report['cases'].append(result)
            for enabled in (False, True):
                arm = 'constructive' if enabled else 'ordinary'
                expected = c.constructive if enabled else c.ordinary
                ref = project_reference(c, enabled)
                net, labels = export_net(c, enabled)
                prefix = directory / f'{c.name}-{arm}'
                infile, outfile = prefix.with_suffix('.net'), prefix.with_suffix('.aut')
                infile.write_text(net)
                command = [solver, '-R', '-s', '0', '-aut', '-sp', '0', '-tp', '1', '-wp', '0', str(infile), str(outfile)]
                started = time.monotonic()
                p = subprocess.run(command, capture_output=True, text=True, timeout=20)
                report['external_solver_executed'] = True
                prefix.with_suffix('.stdout').write_text(p.stdout)
                prefix.with_suffix('.stderr').write_text(p.stderr)
                if p.returncode or p.stderr.strip() or not outfile.is_file():
                    raise RuntimeError(f'TINA execution not accepted: {c.name}/{arm}, code={p.returncode}')
                ticks, states, edges = read_aut(outfile.read_text(), labels, c.horizon)
                expected_ticks = {g: list(range(t, c.horizon + 1)) for g, t in expected.items()}
                actual = {g: ts[0] for g, ts in ticks.items()}
                result['arms'][arm] = {'hand_expected': expected, 'G2': ref, 'TINA': actual,
                                      'TINA_goal_ticks': ticks, 'states': states, 'edges': edges,
                                      'command': command, 'net_sha256': sha(infile), 'aut_sha256': sha(outfile),
                                      'elapsed_seconds': time.monotonic() - started}
                save()
                if not (ref == expected == actual and ticks == expected_ticks):
                    raise AssertionError(f'outcome mismatch: {c.name}/{arm}')
            result['GOG'] = len(set(result['arms']['constructive']['TINA']) - set(result['arms']['ordinary']['TINA']))
            save()
        report['status'] = 'PASS_SCOPED_CONFORMANCE'
    except Exception as exc:
        report['status'] = 'BLOCKED_OR_MISMATCH'
        report['error'] = repr(exc)
        save()
        raise
    save()
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--tina', default='tina')
    p.add_argument('--output', type=Path, required=True)
    args = p.parse_args()
    run(args.tina, args.output.resolve())
