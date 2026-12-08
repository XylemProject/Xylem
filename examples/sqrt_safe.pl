# xylem:job xylem:math.sqrt_safe
# xylem:function sqrt_safe_pl

sub sqrt_safe_pl {
    my ($x) = @_;
    if ($x < 0) {
        return undef;
    }
    return sqrt($x);
}
