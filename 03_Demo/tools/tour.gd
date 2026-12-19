extends SceneTree
# Deterministic 60-second, 24 fps replay for the five-plane demo.
# Captures only the game viewport. Does not alter the playable project.
var demo
func _initialize():
    call_deferred("shoot")
func shoot():
    var folder=OS.get_cmdline_user_args()[0]
    demo=load("res://Flight.tscn").instantiate()
    root.add_child(demo)
    demo.set_physics_process(false)
    for frame in range(1440):
        var i=frame/288
        var k=frame%288
        if k==0:
            demo.show_hangar(i)
            print("SHOT ",i)
        if k==58:demo.launch()
        if k==242:demo.answer(demo.CRAFT[i][11])
        if demo.mode==demo.Phase.GROUND or demo.mode==demo.Phase.AIR:
            demo.advance(1./24.,true,k>=129)
        else:demo._physics_process(1./24.)
        await RenderingServer.frame_post_draw
        var shot=root.get_texture().get_image()
        if shot==null or shot.is_empty():
            quit(2)
            return
        var err=shot.save_jpg(folder.path_join("%04d.jpg"%frame),.948)
        if err!=OK:
            quit(3)
            return
        if k==287:
            print("END ",i," ",demo.solved.size())
    print("TOUR=1440 SOLVED=",demo.solved.size())
    quit(0 if demo.solved.size()==5 else 1)

