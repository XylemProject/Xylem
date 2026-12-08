// xylem:job xylem:math.sign
// xylem:function sign_cpp

extern "C" int sign_cpp(int value) {
    if (value < 0) {
        return -1;
    }
    if (value > 0) {
        return 1;
    }
    return 0;
}
