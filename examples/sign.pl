# xylem:job xylem:math.sign
# xylem:function sign_pl

sub sign_pl {
    my ($value) = @_;
    if ($value < 0) {
        return -1;
    }
    if ($value > 0) {
        return 1;
    }
    return 0;
}
