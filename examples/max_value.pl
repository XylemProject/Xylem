# xylem:job xylem:math.max_value
# xylem:function max_value_pl

sub max_value_pl {
    my ($left, $right) = @_;
    if ($left > $right) {
        return $left;
    }
    return $right;
}
