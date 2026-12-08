# xylem:job xylem:math.pulse_wave
# xylem:function pulse_wave_pl

use POSIX ();

# Python a % b: floor-mod with the sign of b (Perl's % is integer-only), CPython's float rule.
sub pulse_wave_pl_pymod {
    my ($x, $y) = @_;
    my $m = POSIX::fmod($x, $y);
    if ($m != 0) {
        $m += $y if (($y < 0) xor ($m < 0));
    } else {
        $m = $y < 0 ? -0.0 : 0.0;
    }
    return $m;
}

sub pulse_wave_pl {
    my ($x, $duty) = @_;
    if ($duty <= 0 || $duty >= 1) {
        return undef;
    }
    return pulse_wave_pl_pymod($x, 1) < $duty ? 1 : 0;
}
