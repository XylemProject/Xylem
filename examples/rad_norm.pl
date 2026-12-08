# xylem:job xylem:math.rad_norm
# xylem:function rad_norm_pl

use POSIX ();

# Python a % b: floor-mod with the sign of b (Perl's % is integer-only), CPython's float rule.
sub rad_norm_pl_pymod {
    my ($x, $y) = @_;
    my $m = POSIX::fmod($x, $y);
    if ($m != 0) {
        $m += $y if (($y < 0) xor ($m < 0));
    } else {
        $m = $y < 0 ? -0.0 : 0.0;
    }
    return $m;
}

sub rad_norm_pl {
    my ($r) = @_;
    return rad_norm_pl_pymod($r, 2 * 3.141592653589793);
}
