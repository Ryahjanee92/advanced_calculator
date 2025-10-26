import pytest

from app.operations import OperationFactory, OperationError


def test_add():
	add = OperationFactory.create("add")
	assert add(1, 2) == 3


def test_sub():
	sub = OperationFactory.create("sub")
	assert sub(5, 3) == 2


def test_mul():
	mul = OperationFactory.create("mul")
	assert mul(4, 2.5) == 10.0


def test_div():
	div = OperationFactory.create("div")
	assert div(5, 2) == 2.5


def test_divide_by_zero_raises_operation_error():
	div = OperationFactory.create("div")
	with pytest.raises(OperationError):
		div(1, 0)


def test_unknown_operation_raises_operation_error():
	with pytest.raises(OperationError):
		OperationFactory.create("unknown")
