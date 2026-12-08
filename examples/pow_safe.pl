# xylem:job xylem:math.pow_safe
# xylem:function pow_safe_pl

use POSIX ();

# math.isfinite: inf - inf and nan - nan are nan, never 0.
sub pow_safe_pl_isfinite {
    my $v = shift;
    return ($v - $v) == 0;
}

sub pow_safe_pl {
    my ($base, $exponent) = @_;
    my $e = $exponent;
    if ($base < 0 && !(pow_safe_pl_isfinite($e) && $e == POSIX::floor($e))) {
        return 0.0;
    }
    return $base ** $exponent;
}
