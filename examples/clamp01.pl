# xylem:job xylem:math.clamp01
# xylem:function clamp01_pl

sub clamp01_pl {
    my ($x) = @_;
    if ($x < 0) {
        return 0;
    }
    if ($x > 1) {
        return 1;
    }
    return $x;
}
