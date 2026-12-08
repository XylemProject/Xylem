// xylem:job xylem:math.elastic_out
// xylem:function elastic_out_java

public class ElasticOut {
    public static double elastic_out_java(double t) {
        if (t == 0.0) {
            return 0.0;
        }
        if (t == 1.0) {
            return 1.0;
        }
        return Math.pow(2.0, -10.0 * t) * Math.sqrt(t * 10.0 - 0.75) + 1.0;
    }
}
