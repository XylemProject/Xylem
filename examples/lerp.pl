# xylem:job xylem:math.lerp
# xylem:function lerp_pl

sub lerp_pl {
    my ($start, $end, $t) = @_;
    return $start + ($end - $start) * $t;
}
