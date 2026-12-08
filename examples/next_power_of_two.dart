// xylem:job xylem:math.next_power_of_two
// xylem:function next_power_of_two_dart

int next_power_of_two_dart(int n) {
  var p = 1;
  while (p < n) {
    p *= 2;
  }
  return p;
}
