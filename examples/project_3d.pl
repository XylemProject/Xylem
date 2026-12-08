# xylem:job xylem:math.project_3d
# xylem:function project_3d_pl

sub project_3d_pl {
    my ($vx, $vy, $vz, $ox, $oy, $oz) = @_;
    my $denom = $ox * $ox + $oy * $oy + $oz * $oz;
    return (0.0, 0.0, 0.0) if $denom == 0;
    my $scale = ($vx * $ox + $vy * $oy + $vz * $oz) / $denom;
    return ($scale * $ox, $scale * $oy, $scale * $oz);
}
