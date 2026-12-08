# xylem:job xylem:math.expo_in
# xylem:function expo_in_pl

sub expo_in_pl {
    my ($t) = @_;
    return $t == 0 ? 0 : 2 ** (10 * ($t - 1));
}
