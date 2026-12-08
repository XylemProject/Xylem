# xylem:job xylem:math.is_power_of_two
# xylem:function is_power_of_two_pl

sub is_power_of_two_pl {
    my ($n) = @_;
    return $n > 0 && ($n & ($n - 1)) == 0;
}
