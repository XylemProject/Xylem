# xylem:job xylem:math.deg_lerp_safe
# xylem:function deg_lerp_safe_pl

use POSIX ();

# math.isfinite: inf - inf and nan - nan are nan, never 0.
sub deg_lerp_safe_pl_isfinite {
    my $v = shift;
    return ($v - $v) == 0;
}

# Python a % b: floor-mod with the sign of b (Perl's % is integer-only), CPython's float rule.
sub deg_lerp_safe_pl_pymod {
    my ($x, $y) = @_;
    my $m = POSIX::fmod($x, $y);
    if ($m != 0) {
        $m += $y if (($y < 0) xor ($m < 0));
    } else {
        $m = $y < 0 ? -0.0 : 0.0;
    }
    return $m;
}

sub deg_lerp_safe_pl {
    my ($a_, $b_, $t) = @_;
    if (!(deg_lerp_safe_pl_isfinite($a_) && deg_lerp_safe_pl_isfinite($b_) && deg_lerp_safe_pl_isfinite($t))) {
        return undef;
    }
    my $d = deg_lerp_safe_pl_pymod($b_ - $a_ + 180, 360) - 180;
    return $a_ + $d * $t;
}
