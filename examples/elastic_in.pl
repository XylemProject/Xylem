# xylem:job xylem:math.elastic_in
# xylem:function elastic_in_pl

sub elastic_in_pl {
    my ($t) = @_;
    if ($t == 0) {
        return 0;
    }
    if ($t == 1) {
        return 1;
    }
    return -(2 ** (10 * $t - 10)) * ($t * 10 - 10.75) ** 0.5;
}
