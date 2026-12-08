# xylem:job xylem:math.log10_safe
# xylem:function log10_safe_pl

use POSIX ();

# math.isfinite: inf - inf and nan - nan are nan, never 0.
sub log10_safe_pl_isfinite {
    my $v = shift;
    return ($v - $v) == 0;
}

sub log10_safe_pl {
    my ($x) = @_;
    if (!log10_safe_pl_isfinite($x) || $x <= 0) {
        return undef;
    }
    return POSIX::log10($x);
}
