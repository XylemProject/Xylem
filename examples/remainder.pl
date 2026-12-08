# xylem:job xylem:math.remainder
# xylem:function remainder_pl

use POSIX ();

# math.isfinite: inf - inf and nan - nan are nan, never 0.
sub remainder_pl_isfinite {
    my $v = shift;
    return ($v - $v) == 0;
}

# math.remainder: IEEE 754 remainder, CPython's algorithm.
sub remainder_pl_remainder {
    my ($x, $y) = @_;
    my $absx = abs($x);
    my $absy = abs($y);
    my $m = POSIX::fmod($absx, $absy);
    my $c = $absy - $m;
    my $r;
    if ($m < $c) {
        $r = $m;
    } elsif ($m > $c) {
        $r = -$c;
    } else {
        $r = $m - 2.0 * POSIX::fmod(0.5 * ($absx - $m), $absy);
    }
    return $x < 0 ? -$r : $r;
}

sub remainder_pl {
    my ($x, $y) = @_;
    if (!(remainder_pl_isfinite($x) && remainder_pl_isfinite($y)) || $y == 0) {
        return undef;
    }
    return remainder_pl_remainder($x, $y);
}
