# xylem:job xylem:math.cbrt
# xylem:function cbrt_pl

# math.copysign: magnitude of x with the sign of y (sign of zero included).
sub cbrt_pl_copysign {
    my ($x, $y) = @_;
    my $m = abs($x);
    return ($y < 0 || ($y == 0 && atan2($y, -1) < 0)) ? -$m : $m;
}

sub cbrt_pl {
    my ($x) = @_;
    return cbrt_pl_copysign(abs($x) ** (1 / 3), $x);
}
