// xylem:job xylem:math.sign
// xylem:function sign_java

public class Sign {
    public static int sign_java(int value) {
        if (value < 0) {
            return -1;
        }
        if (value > 0) {
            return 1;
        }
        return 0;
    }
}
