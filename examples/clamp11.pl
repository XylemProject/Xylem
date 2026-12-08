# xylem:job xylem:math.clamp11
# xylem:function clamp11_pl

sub clamp11_pl {
    my ($x) = @_;
    if ($x < -1) {
        return -1;
    }
    if ($x > 1) {
        return 1;
    }
    return $x;
}
