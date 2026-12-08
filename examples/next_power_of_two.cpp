// xylem:job xylem:math.next_power_of_two
// xylem:function next_power_of_two_cpp
// xylem:signature int(int)

extern "C" int next_power_of_two_cpp(int n) {
    int p = 1;
    while (p < n) {
        p *= 2;
    }
    return p;
}
