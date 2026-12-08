# xylem:job xylem:math.pulse_safe
# xylem:function pulse_safe_pl

use POSIX ();

# math.isfinite: inf - inf and nan - nan are nan, never 0.
sub pulse_safe_pl_isfinite {
    my $v = shift;
    return ($v - $v) == 0;
}

# Python a % b: floor-mod with the sign of b (Perl's % is integer-only), CPython's float rule.
sub pulse_safe_pl_pymod {
    my ($x, $y) = @_;
    my $m = POSIX::fmod($x, $y);
    if ($m != 0) {
        $m += $y if (($y < 0) xor ($m < 0));
    } else {
        $m = $y < 0 ? -0.0 : 0.0;
    }
    return $m;
}

sub pulse_safe_pl {
    my ($x, $duty) = @_;
    if (!(pulse_safe_pl_isfinite($x) && pulse_safe_pl_isfinite($duty))) {
        return undef;
    }
    if ($duty <= 0 || $duty >= 1) {
        return undef;
    }
    return pulse_safe_pl_pymod($x, 1) < $duty ? 1 : 0;
}
