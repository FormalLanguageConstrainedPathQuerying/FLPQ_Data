from flpq_data.queries.mcfpq.generators.interleaved_dyck_grammar import g_d_plus_mcfg
from flpq_data.queries.mcfpq.readwrite.mcfg import mcfg_from_text, mcfg_to_text


def test_g1_plus_small():
    g = g_d_plus_mcfg(1, [("op_0", "cp_0")], [("ob_0", "cb_0")])
    assert g.start_symbol == "S"
    assert g.dimension == 2
    assert g.rank == 2
    text = mcfg_to_text(g)
    parsed = mcfg_from_text(text)
    assert parsed == g
    assert "Po0(op_0)" in text
    assert "Bo0(ob_0)" in text
    assert "P(x1, cp_0) <- Po0(x1)" in text


def test_g2_plus_small():
    g = g_d_plus_mcfg(2, [("op_0", "cp_0")], [("ob_0", "cb_0")])
    assert g.start_symbol == "S"
    assert g.dimension == 2
    assert g.rank == 2
    text = mcfg_to_text(g)
    parsed = mcfg_from_text(text)
    assert parsed == g
    assert "S2(x1, cp_0) <- Po0(x1)" in text
    assert "T2(x1, cb_0) <- Bo0(x1)" in text


def test_terminals_match_labels():
    paren = [("op_0", "cp_0"), ("op_2", "cp_2")]
    bracket = [("ob_1", "cb_1")]
    g = g_d_plus_mcfg(1, paren, bracket)
    text = mcfg_to_text(g)
    for t in ["op_0", "cp_0", "op_2", "cp_2", "ob_1", "cb_1"]:
        assert t in text
    assert "op_1" not in text
