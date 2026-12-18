"""Chuyển đổi đơn vị (chiều dài)"""
from tokenize import group


class ConverterError(Exception):
    """"Lỗi khi chuyển đổi đơn vị"""""


#Ta lấy đơn vị chuẩn là mét
LENGTH_UNITS={
    "mm":0.001,
    "cm":0.01,
    "m":1,
    "km":1000,
    "ft":0.3048,
    "in":0.0254,
    "mile":1609.344,
    "nmile":1852
}
MASS_UNITS={
    "kg":1,
    "g":0.001,
    "mg":0.000001,
    "tan":1000,
    "lb":0.4536,
    "oz":0.02835
}
TO_UNITS={
    "C": lambda x: x,
    "F": lambda x: (x-32)*5/9,
    "K": lambda x: x-273
}
FROM_UNITS={
    "C": lambda c: c,
    "F": lambda c: c*9/5 +32,
    "K": lambda c: c+273,
}
AREA_UNITS={
    "m2":1,
    "cm2":0.001,
    "mm2":0.00001,
    "ha":10000,
    "km2":1000000,
    "acres":4046.8564224,
    "ft2":0.09290304,
    "in2":0.00064516,
}
ABSOLUTE_ZERO= -273
UNIT_GROUPS={
    "length":LENGTH_UNITS,
    "mass":MASS_UNITS,
    "area":AREA_UNITS,
}

def chuyen_doi(value, from_unit, to_unit, group="length"):
    if group=="temperature":
        if from_unit not in TO_UNITS or to_unit not in FROM_UNITS:
            raise ConverterError ("Đơn vị không hợp lệ!")
        celsius=round(TO_UNITS[from_unit](value),10)
        if celsius < ABSOLUTE_ZERO:
            raise ConverterError ("Nhiệt độ dưới độ không tuyệt đối!")
        result = FROM_UNITS[to_unit](celsius)
    else:
        units = UNIT_GROUPS.get(group)
        if units is None:
            raise ConverterError ("Nhóm đơn vị không hợp lệ!")
        if from_unit not in units or to_unit not in units:
            raise ConverterError ("Đơn vị không hợp lệ!")
        result=value*units[from_unit]/units[to_unit]

    result=round(result,10)
    if result.is_integer():
        result=int(result)
    return result

def lay_nhom():
    return list(UNIT_GROUPS)+["temperature"]

def lay_don_vi(group):
    if group=="temperature":
        return list(TO_UNITS)
    return list(UNIT_GROUPS[group].keys())

if __name__ == "__main__":
    for gia_tri, goc, dich, nhom  in  [(100, "cm", "m", "length"), (1, "mile", "km", "length"),
        (1, "kg", "g", "mass"), (500, "g", "kg", "mass"),
        (1, "lb", "kg", "mass"), (16, "oz", "lb", "mass"),
        (100, "C", "F", "temperature"), (32, "F", "C", "temperature"),
        (0, "C", "K", "temperature"), (-40, "C", "F", "temperature"),
        (0, "K", "C", "temperature"), (-459.67, "F", "K", "temperature"),
        (-300, "C", "K", "temperature"), (1, "kg", "m", "length"),
        (1, "kg", "g", "abc"),(1, "ha", "m2", "area"),
    ]:
        try:
            print(gia_tri, goc,"=" ,chuyen_doi(gia_tri, goc, dich,nhom),dich)
        except ConverterError as e:
            print(gia_tri, goc, "=>", dich, "=>",e)