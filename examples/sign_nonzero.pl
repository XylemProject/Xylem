# xylem:job xylem:math.sign_nonzero
# xylem:function sign_nonzero_pl

sub sign_nonzero_pl {
    my ($x) = @_;
    return ($x > 0 ? 1 : 0) - ($x < 0 ? 1 : 0);
}
