# xylem:job xylem:math.dist
# xylem:function dist_pl

# math.hypot of two values.
sub dist_pl_hypot {
    my ($p, $q) = @_;
    return sqrt($p * $p + $q * $q);
}

sub dist_pl {
    my ($x1, $y1, $x2, $y2) = @_;
    return dist_pl_hypot($x2 - $x1, $y2 - $y1);
}
