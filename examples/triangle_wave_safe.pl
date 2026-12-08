# xylem:job xylem:math.triangle_wave_safe
# xylem:function triangle_wave_safe_pl

use POSIX ();

# math.isfinite: inf - inf and nan - nan are nan, never 0.
sub triangle_wave_safe_pl_isfinite {
    my $v = shift;
    return ($v - $v) == 0;
}

# Python a % b: floor-mod with the sign of b (Perl's % is integer-only), CPython's float rule.
sub triangle_wave_safe_pl_pymod {
    my ($x, $y) = @_;
    my $m = POSIX::fmod($x, $y);
    if ($m != 0) {
        $m += $y if (($y < 0) xor ($m < 0));
    } else {
        $m = $y < 0 ? -0.0 : 0.0;
    }
    return $m;
}

sub triangle_wave_safe_pl {
    my ($x) = @_;
    if (!(triangle_wave_safe_pl_isfinite($x))) {
        return undef;
    }
    return 1 - abs(2 * triangle_wave_safe_pl_pymod($x, 1) - 1);
}
