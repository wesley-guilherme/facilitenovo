/**
 * ARQUIVO: index.ts
 *
 * FUNCAO:
 * Ponto de entrada do Expo/React Native que registra o componente App
 * como raiz da aplicacao.
 */

import 'react-native-gesture-handler';
import { registerRootComponent } from 'expo';


import App from './App';

// registerRootComponent calls AppRegistry.registerComponent('main', () => App);
// It also ensures that whether you load the app in Expo Go or in a native build,
// the environment is set up appropriately
registerRootComponent(App);
