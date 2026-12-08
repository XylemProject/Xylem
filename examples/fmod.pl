# xylem:job xylem:math.fmod
# xylem:function fmod_pl

use POSIX ();

# math.isfinite: inf - inf and nan - nan are nan, never 0.
sub fmod_pl_isfinite {
    my $v = shift;
    return ($v - $v) == 0;
}

sub fmod_pl {
    my ($x, $y) = @_;
    if (!(fmod_pl_isfinite($x) && fmod_pl_isfinite($y)) || $y == 0) {
        return undef;
    }
    return POSIX::fmod($x, $y);
}
