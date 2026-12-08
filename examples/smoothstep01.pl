# xylem:job xylem:math.smoothstep01
# xylem:function smoothstep01_pl

sub smoothstep01_pl {
    my ($t) = @_;
    return $t * $t * (3 - 2 * $t);
}
