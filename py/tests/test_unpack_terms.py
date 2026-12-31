from __future__ import absolute_import
from erlpack import unpack
from erlpack.types import Atom, Export, Reference


def test_unpack_old_float():
    # :erlang.term_to_binary([2.5, 1], minor_version: 0)
    assert unpack(b'\x83l\x00\x00\x00\x02c2.50000000000000000000e+00\x00\x00\x00\x00\x00a\x01j') == [2.5, 1]


def test_unpack_new_reference():
    ref, after = unpack(
        b'\x83l\x00\x00\x00\x02r\x00\x03d\x00\x0dnonode@nohost\x01'
        b'\x00\x00\x00\x02\x00\x00\x00\x03\x00\x00\x00\x04a\x01j'
    )
    assert isinstance(ref, Reference)
    assert ref.node == Atom('nonode@nohost')
    assert ref.creation == 1
    assert ref.ref_id == (2, 3, 4)
    assert after == 1


def test_unpack_export():
    # [&:lists.map/2, 1]
    export, after = unpack(b'\x83l\x00\x00\x00\x02qd\x00\x05listsd\x00\x03mapa\x02a\x01j')
    assert isinstance(export, Export)
    assert (export.module, export.function, export.arity) == ('lists', 'map', 2)
    assert after == 1
