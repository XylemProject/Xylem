# xylem:job xylem:math.angle_diff_deg
# xylem:function angle_diff_deg_pl

use POSIX ();

# Python a % b: floor-mod with the sign of b (Perl's % is integer-only), CPython's float rule.
sub angle_diff_deg_pl_pymod {
    my ($x, $y) = @_;
    my $m = POSIX::fmod($x, $y);
    if ($m != 0) {
        $m += $y if (($y < 0) xor ($m < 0));
    } else {
        $m = $y < 0 ? -0.0 : 0.0;
    }
    return $m;
}

sub angle_diff_deg_pl {
    my ($a_, $b_) = @_;
    my $d = angle_diff_deg_pl_pymod($b_ - $a_ + 180, 360) - 180;
    if ($d == -180) {
        $d = 180;
    }
    return $d;
}
