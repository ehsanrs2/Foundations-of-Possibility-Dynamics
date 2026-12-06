"""Offline exporter/parser and project API controls, not external execution."""
import unittest
from experiments.p1_r16z_s6c1_tina import fixtures, export_net, read_aut, project_reference

class TinaContractTests(unittest.TestCase):
    def test_frozen_fixture_count_and_permissions(self):
        self.assertEqual(len(fixtures()), 11)
        for c in fixtures():
            for enabled in (False, True):
                net, labels = export_net(c, enabled)
                self.assertEqual(sum(x[0]=='probe' for x in labels.values()), len(c.goals)*(c.horizon+1))
                self.assertEqual(sum(x[0]=='wait' for x in labels.values()), c.horizon)
                self.assertIn('pl t0 (1)', net)
                if not enabled:
                    for i,a in enumerate(c.actions):
                        if a.generative:
                            self.assertFalse(any(n.startswith(f'act_{t}_{i}_') for t in range(c.horizon) for n in labels))

    def test_output_required_never_absent_variant(self):
        for c in fixtures():
            if c.name == 'output_required_but_absent':
                _, labels = export_net(c, True)
                self.assertNotIn('act_0_0_0', labels)
                self.assertIn('act_0_0_1', labels)

    def test_weighted_resource_arc(self):
        c = next(c for c in fixtures() if c.name == 'weighted_consumption')
        net, _ = export_net(c, True)
        self.assertIn('r0*2', net)

    def test_valid_graph(self):
        labels={'wait_0':('wait',0,None),'probe_1_0':('probe',1,'g')}
        self.assertEqual(read_aut('des (0,2,2)\n(0,"wait_0",1)\n(1,"probe_1_0",1)\n', labels, 1), ({'g':[1]},2,2))

    def test_fail_closed_graph(self):
        labels={'wait_0':('wait',0,None),'probe_1_0':('probe',1,'g')}
        for text in ('des (0,2,2)\n(0,"wait_0",1)', 'des (0,0,1)',
                     'des (0,1,2)\n(0,"bad",1)', 'des (0,1,2)\n(0,"wait_0",0)',
                     'des (0,2,3)\n(0,"wait_0",1)\n(1,"probe_1_0",2)'):
            with self.subTest(text=text), self.assertRaises(ValueError):
                read_aut(text, labels, 1)

    def test_project_reference_matches_frozen_expected_maps(self):
        for c in fixtures():
            for enabled in (False, True):
                with self.subTest(case=c.name, construction=enabled):
                    self.assertEqual(project_reference(c, enabled),
                                     c.constructive if enabled else c.ordinary)

if __name__ == '__main__': unittest.main()
