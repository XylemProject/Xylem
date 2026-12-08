# xylem:job xylem:math.abs_value
# xylem:function abs_value_pl

sub abs_value_pl {
    my ($value) = @_;
    if ($value < 0) {
        return -$value;
    }
    return $value;
}
