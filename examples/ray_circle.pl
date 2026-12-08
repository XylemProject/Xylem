# xylem:job xylem:physics.ray_circle
# xylem:function ray_circle_pl

sub ray_circle_pl {
    my ($rx, $ry, $rdx, $rdy, $cx, $cy, $cr) = @_;
    my $fx = $rx - $cx;
    my $fy = $ry - $cy;
    my $c = $fx * $fx + $fy * $fy - $cr * $cr;
    return 0.0 if $c <= 0;
    my $a = $rdx * $rdx + $rdy * $rdy;
    return -1.0 if $a == 0;
    my $b = $fx * $rdx + $fy * $rdy;
    my $disc = $b * $b - $a * $c;
    return -1.0 if $disc < 0;
    my $t = (-$b - sqrt($disc)) / $a;
    return -1.0 if $t < 0;
    return $t;
}
