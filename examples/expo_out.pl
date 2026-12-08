# xylem:job xylem:math.expo_out
# xylem:function expo_out_pl

sub expo_out_pl {
    my ($t) = @_;
    return $t == 1 ? 1 : 1 - 2 ** (-10 * $t);
}
