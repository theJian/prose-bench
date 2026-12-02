package com.saif.tcp.server;

import java.io.IOException;
import java.net.ServerSocket;

/**
 * Listens on TCP port 5000 and starts one {@link ServerThread} per accepted socket.
 * Each worker handles its own line-based echo session and closes its socket.
 * If opening the listener or accepting a connection throws an {@link IOException},
 * the server logs the error and stops listening.
 */
public class Main {

    public static void main(String[] args) {
        try (ServerSocket serverSocket = new ServerSocket(5000)) {
            while (true) {
                new ServerThread(serverSocket.accept()).start();
            }

        } catch (IOException e) {
            System.out.println("Server Error: " + e.getMessage());
        }
    }
}
