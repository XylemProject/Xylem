# xylem:job xylem:math.clamp_angle_safe
# xylem:function clamp_angle_safe_pl

use POSIX ();

# math.isfinite: inf - inf and nan - nan are nan, never 0.
sub clamp_angle_safe_pl_isfinite {
    my $v = shift;
    return ($v - $v) == 0;
}

# Python a % b: floor-mod with the sign of b (Perl's % is integer-only), CPython's float rule.
sub clamp_angle_safe_pl_pymod {
    my ($x, $y) = @_;
    my $m = POSIX::fmod($x, $y);
    if ($m != 0) {
        $m += $y if (($y < 0) xor ($m < 0));
    } else {
        $m = $y < 0 ? -0.0 : 0.0;
    }
    return $m;
}

sub clamp_angle_safe_pl {
    my ($a_, $lo, $hi) = @_;
    if (!(clamp_angle_safe_pl_isfinite($a_) && clamp_angle_safe_pl_isfinite($lo) && clamp_angle_safe_pl_isfinite($hi))) {
        return undef;
    }
    my $span = clamp_angle_safe_pl_pymod($hi - $lo, 360);
    my $off = clamp_angle_safe_pl_pymod($a_ - $lo, 360);
    if ($off <= $span) {
        return clamp_angle_safe_pl_pymod($lo + $off, 360);
    }
    if ($off - $span <= 360 - $off) {
        return clamp_angle_safe_pl_pymod($hi, 360);
    }
    return clamp_angle_safe_pl_pymod($lo, 360);
}
