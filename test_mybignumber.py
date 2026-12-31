from mybignumber import MyBigNumber

cal=MyBigNumber()

assert cal.sum("7363", "12989") == "20352"
assert cal.sum("18293", "182378") == "200671"
assert cal.sum("92", "00") == "92"
assert cal.sum("999", "1") == "1000"
assert cal.sum("0", "0") == "0"

print("All 5 tests passed!")