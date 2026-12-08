// xylem:job xylem:math.elastic_in
// xylem:function elastic_in_java

public class ElasticIn {
    public static double elastic_in_java(double t) {
        if (t == 0.0) {
            return 0.0;
        }
        if (t == 1.0) {
            return 1.0;
        }
        return -Math.pow(2.0, 10.0 * t - 10.0) * Math.sqrt(t * 10.0 - 10.75);
    }
}
