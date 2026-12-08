# xylem:job xylem:math.min_value
# xylem:function min_value_pl

sub min_value_pl {
    my ($left, $right) = @_;
    if ($left < $right) {
        return $left;
    }
    return $right;
}
