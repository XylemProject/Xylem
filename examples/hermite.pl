# xylem:job xylem:math.hermite
# xylem:function hermite_pl

sub hermite_pl {
    my ($t) = @_;
    return $t * $t * (3 - 2 * $t);
}
