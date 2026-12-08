# xylem:job xylem:math.elastic_out
# xylem:function elastic_out_pl

sub elastic_out_pl {
    my ($t) = @_;
    if ($t == 0) {
        return 0;
    }
    if ($t == 1) {
        return 1;
    }
    return 2 ** (-10 * $t) * ($t * 10 - 0.75) ** 0.5 + 1;
}
