# Copyright (c) 2021, Morten Veng
# Euler-Lagrange Solver
# (https://www.mathworks.com/matlabcentral/fileexchange/93275-euler-lagrange-solver),
# MATLAB Central File Exchange. Retrieved December 27, 2021.
# All rights reserved.
#
# Redistribution and use in source and binary forms, with or without
# modification, are permitted provided that the following conditions are met:
#
# * Redistributions of source code must retain the above copyright notice, this
#   list of conditions and the following disclaimer.
#
# * Redistributions in binary form must reproduce the above copyright notice,
#   this list of conditions and the following disclaimer in the documentation
#   and/or other materials provided with the distribution
#
# * Neither the name of  nor the names of its
#   contributors may be used to endorse or promote products derived from this
#   software without specific prior written permission.
#
# THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
# AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
# IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
# DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT OWNER OR CONTRIBUTORS BE LIABLE
# FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
# DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
# SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
# CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY,
# OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
# OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.

"""Euler–Lagrange equations for an autonomous mechanical system."""

import sympy as sp
from IPython.display import Math, display


def mechanics_latex(expr, q, dq):
    """Typeset each coordinate's time derivatives with dots."""
    # Keep a mass label such as mg distinct from a product of m and g.
    labels = {
        "mg": "m_g",
        "MD": "M_D",
        "MG": "M_G",
        "mw": "m_w",
        "mT": "m_T",
        "mW": "m_W",
        "JB": "J_B",
        "JG": "J_G",
        "JW": "J_W",
        "JBG": "J_{BG}",
        "JbW": "J_{bW}",
        "ls": "l_s",
        "lS": "l_S",
        "LG": "L_G",
    }
    names = {s: labels[s.name] for s in expr.free_symbols if s.name in labels}
    for coord, rate in zip(q, dq):
        label = sp.latex(coord)
        names[rate] = rf"\dot{{{label}}}"
        names[sp.Symbol("d" + str(rate), real=True)] = rf"\ddot{{{label}}}"

    def typeset(value):
        return sp.latex(value, symbol_names=names)

    def wrap_sum(value):
        # Break only between complete signed terms, never within a product.
        if not value.is_Add:
            return typeset(value)
        # Reserve extra room for the left-hand side and fraction bar.
        # Token length estimates width without relying on a particular font.
        row_budget = 195
        rows = []
        line = ""
        for term in value.as_ordered_terms():
            negative = term.could_extract_minus_sign()
            sign = "-" if negative else ("+" if line or rows else "")
            token = sign + typeset(-term if negative else term)
            if line and len(line) + len(token) > row_budget:
                rows.append(line)
                line = ""
            line += token
        if not rows:
            return typeset(value)
        rows.append(line)
        return (
            r"\begin{aligned}"
            + r"\\ ".join("&" + row for row in rows)
            + r"\end{aligned}"
        )

    if len(typeset(expr)) < 290:
        return typeset(expr)
    numerator, denominator = sp.fraction(expr)
    if denominator == 1:
        return wrap_sum(expr)
    return rf"\frac{{{wrap_sum(numerator)}}}{{{wrap_sum(denominator)}}}"


def euler_lagrange(q, dq, lagrangian, forces, verbosity=0):
    """Isolate one acceleration per row, retaining any coupling to other rows.

    q and dq contain matching real coordinate and rate symbols. Use consistent
    units for the Lagrangian and the generalized forces (torques for angles).
    The returned column contains the right-hand sides, in coordinate order.
    Level 1 displays each equation. Level 2 includes the derivative terms.
    """
    if not len(q) == len(dq) == len(forces):
        raise ValueError("Supply one rate and one generalized force per coordinate.")

    ddq = [sp.Symbol("d" + str(rate), real=True) for rate in dq]
    state = [*q, *dq]
    velocity = sp.Matrix([*dq, *ddq])
    equations = []

    for coord, rate, acc, force in zip(q, dq, ddq, forces):
        gradient = lagrangian.diff(coord)
        momentum = lagrangian.diff(rate)
        # The momentum depends on both the configuration and the rates.
        derivative = (sp.Matrix([momentum]).jacobian(state) * velocity)[0]
        rhs = sp.solve(derivative - gradient - force, acc)
        if len(rhs) != 1:
            raise ValueError(f"No unique expression for {acc}.")

        equations.append(sp.simplify(sp.expand(rhs[0])))
        if verbosity > 1:
            display(Math(rf"\partial_{{{sp.latex(coord)}}}L={sp.latex(gradient)}"))
            display(Math(rf"\dot{{p}}_{{{sp.latex(coord)}}}={sp.latex(derivative)}"))

    if verbosity:
        for coord, rhs in zip(q, equations):
            display(Math(rf"\ddot{{{sp.latex(coord)}}}={mechanics_latex(rhs, q, dq)}"))
    return sp.Matrix(equations)
