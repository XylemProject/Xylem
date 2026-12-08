# xylem:job xylem:math.square_wave
# xylem:function square_wave_pl

use POSIX ();

# Python a % b: floor-mod with the sign of b (Perl's % is integer-only), CPython's float rule.
sub square_wave_pl_pymod {
    my ($x, $y) = @_;
    my $m = POSIX::fmod($x, $y);
    if ($m != 0) {
        $m += $y if (($y < 0) xor ($m < 0));
    } else {
        $m = $y < 0 ? -0.0 : 0.0;
    }
    return $m;
}

sub square_wave_pl {
    my ($x) = @_;
    return square_wave_pl_pymod($x, 2) < 1 ? 1 : 0;
}
