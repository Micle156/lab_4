from .errors import InvalidTypeError, InvalidValueError


def fast_pow_iter(base, exponent):
    if isinstance(exponent, bool) or not isinstance(exponent, int):
        raise InvalidTypeError(
            "показатель должен быть целым числом"
            )
    if exponent < 0:
        raise InvalidValueError(
            "показатель должен быть неотрицательным числом"
            )
    result = 1
    while exponent > 0:
        if exponent % 2 == 1:
            result *= base
        base *= base
        exponent //= 2
    return result

def fast_pow_valid(base, exponent):
    if exponent == 0:
        return 1
    r = fast_pow_valid(base, exponent // 2)
    if exponent % 2 == 0:
        return r * r 
    else:
        return r * r * base

def fast_pow(base, exponent):
    if isinstance(exponent, bool) or not isinstance(exponent, int):
        raise InvalidTypeError(
            "показатель должен быть целым числом"
            )
    if exponent < 0:
        raise InvalidValueError(
            "показатель должен быть неотрицательным числом"
            )
    return fast_pow_valid(base, exponent)