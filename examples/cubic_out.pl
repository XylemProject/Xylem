# xylem:job xylem:math.cubic_out
# xylem:function cubic_out_pl

sub cubic_out_pl {
    my ($t) = @_;
    return 1 - (1 - $t) ** 3;
}
