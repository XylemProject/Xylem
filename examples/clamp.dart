// xylem:job xylem:util.clamp
// xylem:function clamp_dart

int clamp_dart(int value, int minimum, int maximum) {
  if (value < minimum) {
    return minimum;
  }
  if (value > maximum) {
    return maximum;
  }
  return value;
}
