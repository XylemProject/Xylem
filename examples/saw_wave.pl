# xylem:job xylem:math.saw_wave
# xylem:function saw_wave_pl

use POSIX ();

# math.floor: Python returns an int (Perl's int() truncates, so floor first).
sub saw_wave_pl_floori {
    return int(POSIX::floor($_[0]));
}

sub saw_wave_pl {
    my ($x) = @_;
    return $x - saw_wave_pl_floori($x);
}
