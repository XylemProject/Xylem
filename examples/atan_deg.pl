# xylem:job xylem:math.atan_deg
# xylem:function atan_deg_pl

use POSIX ();

# math.isfinite: inf - inf and nan - nan are nan, never 0.
sub atan_deg_pl_isfinite {
    my $v = shift;
    return ($v - $v) == 0;
}

sub atan_deg_pl {
    my ($x) = @_;
    if (!(atan_deg_pl_isfinite($x))) {
        return undef;
    }
    return POSIX::atan($x) * (180.0 / 3.141592653589793);
}
