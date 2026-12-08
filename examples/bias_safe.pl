# xylem:job xylem:math.bias_safe
# xylem:function bias_safe_pl

# math.isfinite: inf - inf and nan - nan are nan, never 0.
sub bias_safe_pl_isfinite {
    my $v = shift;
    return ($v - $v) == 0;
}

sub bias_safe_pl {
    my ($x, $bias) = @_;
    if (!(bias_safe_pl_isfinite($x) && bias_safe_pl_isfinite($bias))) {
        return undef;
    }
    return $x ** (log($bias) / log(0.5));
}
