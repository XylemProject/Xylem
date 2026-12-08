// xylem:job xylem:math.manhattan
// xylem:function manhattan_java

public class Manhattan {
    public static double manhattan_java(double x1, double y1, double x2, double y2) {
        return Math.abs(x2 - x1) + Math.abs(y2 - y1);
    }
}
