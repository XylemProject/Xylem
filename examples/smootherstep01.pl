# xylem:job xylem:math.smootherstep01
# xylem:function smootherstep01_pl

sub smootherstep01_pl {
    my ($t) = @_;
    return $t * $t * $t * ($t * ($t * 6 - 15) + 10);
}
