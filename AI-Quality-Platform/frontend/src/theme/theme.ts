import {

createTheme

} from "@mui/material/styles";

const theme = createTheme({

palette:{

mode:"light",

primary:{

main:"#087f8c"

},

secondary:{

main:"#5b5f97"

},

error:{

main:"#b42318"

},

warning:{

main:"#d97706"

},

success:{

main:"#166534"

},

background:{

default:"#f6f7f4",

paper:"#ffffff"

}

},

shape:{

borderRadius:8

},

typography:{

fontFamily:"Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif",

h1:{

fontWeight:700,

letterSpacing:0

},

h2:{

fontWeight:700,

letterSpacing:0

},

h3:{

fontWeight:700,

letterSpacing:0

},

button:{

fontWeight:700,

textTransform:"none",

letterSpacing:0

}

},

components:{

MuiPaper:{

styleOverrides:{

root:{

backgroundImage:"none"

}

}

},

MuiButton:{

styleOverrides:{

root:{

borderRadius:8

}

}

}

}

});

export default theme;
