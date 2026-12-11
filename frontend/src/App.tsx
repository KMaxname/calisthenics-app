import Grid from '@mui/material/Grid';
import { Header } from '@/app/layout/Header';
import React from 'react';
import { WgerRoutes } from "@/routes";


function App() {

    return (
        (<Grid container>
            <Grid size={12}>
                <Header />
            </Grid>
            <Grid size={12}>
                <WgerRoutes />
            </Grid>
            <Grid size={12} sx={{ height: { xs: 72, sm: 0 } }} />
        </Grid>)
    );
}

export default App;
