# xylem:job xylem:util.clamp
# xylem:function clamp_pl

sub clamp_pl {
    my ($value, $minimum, $maximum) = @_;
    return $minimum if $value < $minimum;
    return $maximum if $value > $maximum;
    return $value;
}
