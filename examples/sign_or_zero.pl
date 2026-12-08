# xylem:job xylem:math.sign_or_zero
# xylem:function sign_or_zero_pl

sub sign_or_zero_pl {
    my ($x) = @_;
    if ($x < 0) {
        return -1;
    }
    if ($x > 0) {
        return 1;
    }
    return 0;
}
