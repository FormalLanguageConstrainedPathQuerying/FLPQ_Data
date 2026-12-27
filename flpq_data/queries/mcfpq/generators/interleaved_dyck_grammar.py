"""Returns an MCFG approximating interleaved Dyck reachability.

The grammar family follows the implementation of Conrado et al.,
"Program Analysis via Multiple Context Free Language Reachability"
(POPL 2025, arXiv:2411.06383), used to produce the paper's ``L(G_d^+)``
reference values (``interleaved_dyck_{1,2}_dim`` in the artifact).

Examples
--------
>>> from flpq_data.queries.mcfpq.generators.interleaved_dyck_grammar import (
...     g_d_plus_mcfg,
... )
>>> g = g_d_plus_mcfg(1, [("op_0", "cp_0")], [("ob_0", "cb_0")])
>>> g.start_symbol
'S'
"""

import logging
from typing import List, Tuple

from flpq_data.queries.mcfpq.readwrite.mcfg import MCFG, MCFGRule

__all__ = ["g_d_plus_mcfg"]


def _label_id(label: str) -> str:
    return label.rsplit("_", 1)[1]


def _paren_rules(paren_types: List[Tuple[str, str]], d: int) -> List[MCFGRule]:
    rules: List[MCFGRule] = []
    for op, cp in paren_types:
        po = f"Po{_label_id(op)}"
        rules.append(MCFGRule(po, ((op,),)))
        if d == 1:
            rules.append(MCFGRule("P", (("x1",), (cp,)), ((po, ("x1",)),)))
        else:
            rules.append(MCFGRule("S2", (("x1",), (cp,)), ((po, ("x1",)),)))
            rules.append(MCFGRule("S", (("x1", cp),), ((po, ("x1",)),)))
    return rules


def _bracket_rules(bracket_types: List[Tuple[str, str]], d: int) -> List[MCFGRule]:
    rules: List[MCFGRule] = []
    for ob, cb in bracket_types:
        bo = f"Bo{_label_id(ob)}"
        rules.append(MCFGRule(bo, ((ob,),)))
        if d == 1:
            rules.append(MCFGRule("B", (("x1",), (cb,)), ((bo, ("x1",)),)))
        else:
            rules.append(MCFGRule("T2", (("x1",), (cb,)), ((bo, ("x1",)),)))
            rules.append(MCFGRule("S", (("x1", cb),), ((bo, ("x1",)),)))
    return rules


def _dim1(
    paren_types: List[Tuple[str, str]], bracket_types: List[Tuple[str, str]]
) -> List[MCFGRule]:
    rules: List[MCFGRule] = [MCFGRule("Eps", (("eps",),))]
    rules.extend(_paren_rules(paren_types, 1))
    rules.extend(_bracket_rules(bracket_types, 1))
    rules.extend(
        [
            MCFGRule("S", (("eps",),)),
            MCFGRule("S", (("normal",),)),
            MCFGRule("S", (("x1", "y1"),), (("S", ("x1",)), ("S", ("y1",)))),
        ]
    )
    if paren_types:
        rules.append(
            MCFGRule("S", (("y1", "x1", "y2"),), (("S", ("x1",)), ("P", ("y1", "y2"))))
        )
    if bracket_types:
        rules.append(
            MCFGRule("S", (("y1", "x1", "y2"),), (("S", ("x1",)), ("B", ("y1", "y2"))))
        )
    return rules


def _dim2(
    paren_types: List[Tuple[str, str]], bracket_types: List[Tuple[str, str]]
) -> List[MCFGRule]:
    rules: List[MCFGRule] = [MCFGRule("Eps", (("eps",),))]
    rules.extend(_paren_rules(paren_types, 2))
    rules.extend(_bracket_rules(bracket_types, 2))
    rules.extend(
        [
            MCFGRule("S", (("eps",),)),
            MCFGRule("S", (("normal",),)),
            MCFGRule("S", (("x1", "y1"),), (("S", ("x1",)), ("S", ("y1",)))),
        ]
    )
    for name in ("S2", "T2"):
        rules.append(
            MCFGRule(
                name,
                (("y1", "x1"), ("x2", "y2")),
                ((name, ("x1", "x2")), (name, ("y1", "y2"))),
            )
        )
        rules.append(
            MCFGRule(
                name, (("y1", "x1"), ("x2",)), ((name, ("x1", "x2")), ("S", ("y1",)))
            )
        )
        rules.append(
            MCFGRule(
                name, (("x1", "y1"), ("x2",)), ((name, ("x1", "x2")), ("S", ("y1",)))
            )
        )
        rules.append(
            MCFGRule(
                name, (("x1",), ("y1", "x2")), ((name, ("x1", "x2")), ("S", ("y1",)))
            )
        )
        rules.append(
            MCFGRule(
                name, (("x1",), ("x2", "y1")), ((name, ("x1", "x2")), ("S", ("y1",)))
            )
        )
    rules.append(
        MCFGRule(
            "S2",
            (("y1", "x1", "y2"), ("x2",)),
            (("S2", ("x1", "x2")), ("T2", ("y1", "y2"))),
        )
    )
    rules.append(
        MCFGRule(
            "T2",
            (("y1", "x1", "y2"), ("x2",)),
            (("T2", ("x1", "x2")), ("S2", ("y1", "y2"))),
        )
    )
    rules.append(
        MCFGRule(
            "S2",
            (("x1",), ("y1", "x2", "y2")),
            (("S2", ("x1", "x2")), ("T2", ("y1", "y2"))),
        )
    )
    rules.append(
        MCFGRule(
            "T2",
            (("x1",), ("y1", "x2", "y2")),
            (("T2", ("x1", "x2")), ("S2", ("y1", "y2"))),
        )
    )
    rules.append(
        MCFGRule("S", (("x1", "x2", "z1"),), (("S2", ("x1", "x2")), ("Eps", ("z1",))))
    )
    rules.append(
        MCFGRule("S", (("x1", "x2", "z1"),), (("T2", ("x1", "x2")), ("Eps", ("z1",))))
    )
    rules.append(
        MCFGRule(
            "S",
            (("x1", "y1", "x2", "y2"),),
            (("S2", ("x1", "x2")), ("T2", ("y1", "y2"))),
        )
    )
    rules.append(
        MCFGRule(
            "S",
            (("y1", "x1", "y2", "x2"),),
            (("S2", ("x1", "x2")), ("T2", ("y1", "y2"))),
        )
    )
    return rules


def g_d_plus_mcfg(
    d: int,
    paren_types: List[Tuple[str, str]],
    bracket_types: List[Tuple[str, str]],
    *,
    start_symbol: str = "S",
) -> MCFG:
    """Return the ``G_d^+`` MCFG for interleaved Dyck reachability.

    Parameters
    ----------
    d : int
        Dimension (1 or 2, matching the paper's evaluated grammars).
    paren_types : List[Tuple[str, str]]
        Opening/closing parenthesis labels, e.g. ``[("op_0", "cp_0")]``.
    bracket_types : List[Tuple[str, str]]
        Opening/closing bracket labels, e.g. ``[("ob_0", "cb_0")]``.
    start_symbol : str
        Start symbol (must be ``"S"``).

    Returns
    -------
    mcfg : MCFG
        The ``d``-MCFG grammar ``G_d^+``.

    Examples
    --------
    >>> from flpq_data.queries.mcfpq.generators.interleaved_dyck_grammar import (
    ...     g_d_plus_mcfg,
    ... )
    >>> g = g_d_plus_mcfg(1, [("op_0", "cp_0")], [("ob_0", "cb_0")])
    >>> g.start_symbol
    'S'
    >>> g.dimension
    2
    """
    if start_symbol != "S":
        raise ValueError("start_symbol must be 'S'")
    if d == 1:
        rules = _dim1(paren_types, bracket_types)
    elif d == 2:
        rules = _dim2(paren_types, bracket_types)
    else:
        raise ValueError("d must be 1 or 2")

    mcfg = MCFG(tuple(rules), start_symbol=start_symbol)
    logging.info(
        "Create interleaved Dyck %s with d=%s, paren_types=%s, bracket_types=%s",
        mcfg,
        d,
        paren_types,
        bracket_types,
    )
    return mcfg
