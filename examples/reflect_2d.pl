# xylem:job xylem:math.reflect_2d
# xylem:function reflect_2d_pl

sub reflect_2d_pl {
    my ($vx, $vy, $nx, $ny) = @_;
    my $d = $vx * $nx + $vy * $ny;
    return ($vx - 2 * $d * $nx, $vy - 2 * $d * $ny);
}
