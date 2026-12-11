import { createTheme, ThemeOptions } from '@mui/material/styles';

const fontFamilyBold = [
    '"Open Sans Bold"',
    'sans-serif'
].join(',');

const fontFamilyLight = [
    '"Open Sans Light"',
    'sans-serif'
].join(',');

const themeOptions: ThemeOptions = {

    spacing: 8,
    shape: { borderRadius: 14 },
    typography: {
        h3: {
            fontFamily: fontFamilyBold,
        },
        h4: {
            fontFamily: fontFamilyBold,
        },
        h5: {
            fontFamily: fontFamilyBold,
        },
        h6: {
            fontFamily: fontFamilyBold,
        },
        fontFamily: fontFamilyLight,
    },
    palette: {
        mode: 'light',
        background: { default: '#F5F7F4', paper: '#FFFFFF' },
        text: { primary: '#17231E', secondary: '#64736C' },
        divider: '#E4EAE5',
        primary: {
            main: '#18352D',
        },
        secondary: {
            main: '#B7D96A',
        },
        warning: {
            main: '#D4A94E',
        },
        info: {
            main: '#547B70',
        },
        success: {
            main: '#4E7A4F',
        },
    }
};

export const theme = createTheme(themeOptions);
export const makeTheme = (element: HTMLDivElement) => createTheme(
    {
        ...themeOptions,
        components: {
            MuiPopover: {
                defaultProps: {
                    container: element,
                },
            },
            MuiPopper: {
                defaultProps: {
                    container: element,
                },
            },
            MuiModal: {
                defaultProps: {
                    container: element,
                },
            },
        },
    }
);
