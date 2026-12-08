# xylem:job xylem:math.reflect_3d
# xylem:function reflect_3d_pl

sub reflect_3d_pl {
    my ($vx, $vy, $vz, $nx, $ny, $nz) = @_;
    my $d = $vx * $nx + $vy * $ny + $vz * $nz;
    return ($vx - 2 * $d * $nx, $vy - 2 * $d * $ny, $vz - 2 * $d * $nz);
}
