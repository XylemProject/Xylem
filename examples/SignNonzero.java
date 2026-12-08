// xylem:job xylem:math.sign_nonzero
// xylem:function sign_nonzero_java

public class SignNonzero {
    public static double sign_nonzero_java(double x) {
        if (x > 0.0) { return 1.0; }
        if (x < 0.0) { return -1.0; }
        return 0.0;
    }
}
