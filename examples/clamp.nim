# xylem:job xylem:util.clamp
# xylem:function clamp_nim

proc clamp_nim*(value, minimum, maximum: int): int =
  if value < minimum:
    return minimum
  if value > maximum:
    return maximum
  return value
