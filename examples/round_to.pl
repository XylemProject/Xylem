# xylem:job xylem:math.round_to
# xylem:function round_to_pl

use POSIX ();

# Python a // b: CPython's float floor-division algorithm (exact for integer inputs too).
sub round_to_pl_floordiv {
    my ($x, $y) = @_;
    my $mod = POSIX::fmod($x, $y);
    my $div = ($x - $mod) / $y;
    $div -= 1.0 if $mod != 0 && (($y < 0) xor ($mod < 0));
    if ($div != 0) {
        my $fl = POSIX::floor($div);
        $fl += 1.0 if $div - $fl > 0.5;
        return $fl;
    }
    my $q = $x / $y;
    return ($q < 0 || ($q == 0 && atan2($q, -1) < 0)) ? -0.0 : 0.0;
}

sub round_to_pl {
    my ($x, $step) = @_;
    return round_to_pl_floordiv($x + $step / 2, $step) * $step;
}
