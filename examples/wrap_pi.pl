# xylem:job xylem:math.wrap_pi
# xylem:function wrap_pi_pl

use POSIX ();

# Python a % b: floor-mod with the sign of b (Perl's % is integer-only), CPython's float rule.
sub wrap_pi_pl_pymod {
    my ($x, $y) = @_;
    my $m = POSIX::fmod($x, $y);
    if ($m != 0) {
        $m += $y if (($y < 0) xor ($m < 0));
    } else {
        $m = $y < 0 ? -0.0 : 0.0;
    }
    return $m;
}

sub wrap_pi_pl {
    my ($a_) = @_;
    my $r = wrap_pi_pl_pymod($a_, 2 * 3.141592653589793);
    if ($r > 3.141592653589793) {
        $r -= 2 * 3.141592653589793;
    }
    return $r;
}
